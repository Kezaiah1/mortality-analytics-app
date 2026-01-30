"""
Visualization utilities for mortality analytics
"""
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np
from config.config import CHART_COLORS

def plot_mortality_trends(df, x_col='Year', y_col='Mortality_Rate', group_by=None):
    """Plot mortality trends over time"""
    fig = go.Figure()
    
    if group_by:
        groups = df[group_by].unique()
        colors = px.colors.qualitative.Set3
        for i, group in enumerate(groups):
            group_data = df[df[group_by] == group]
            fig.add_trace(go.Scatter(
                x=group_data[x_col],
                y=group_data[y_col],
                mode='lines+markers',
                name=str(group),
                line=dict(color=colors[i % len(colors)], width=2),
                marker=dict(size=6)
            ))
    else:
        fig.add_trace(go.Scatter(
            x=df[x_col],
            y=df[y_col],
            mode='lines+markers',
            name='Mortality Rate',
            line=dict(color=CHART_COLORS['primary'], width=2),
            marker=dict(size=6)
        ))
    
    fig.update_layout(
        title='Mortality Trends Over Time',
        xaxis_title=x_col,
        yaxis_title=y_col,
        hovermode='x unified',
        template='plotly_white',
        height=500
    )
    return fig

def plot_age_mortality_patterns(df, age_col='Age_Group', mortality_col='Mortality_Rate'):
    """Plot age-specific mortality patterns"""
    age_data = df.groupby(age_col)[mortality_col].mean().sort_index()
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=age_data.index,
        y=age_data.values,
        marker_color=CHART_COLORS['primary'],
        text=age_data.values,
        texttemplate='%{text:.4f}',
        textposition='outside'
    ))
    
    fig.update_layout(
        title='Age-Specific Mortality Patterns',
        xaxis_title='Age Group',
        yaxis_title='Average Mortality Rate',
        template='plotly_white',
        height=500
    )
    return fig

def plot_sex_comparison(df, sex_col='Sex', mortality_col='Mortality_Rate', group_by=None):
    """Plot sex-based mortality comparison"""
    if group_by:
        pivot_data = df.pivot_table(values=mortality_col, index=group_by, columns=sex_col, aggfunc='mean')
        
        fig = go.Figure()
        for sex in pivot_data.columns:
            fig.add_trace(go.Bar(
                x=pivot_data.index,
                y=pivot_data[sex],
                name=sex,
                marker_color=CHART_COLORS['primary'] if sex == 'Male' else CHART_COLORS['secondary']
            ))
        
        fig.update_layout(
            title='Sex-Based Mortality Comparison',
            xaxis_title=group_by,
            yaxis_title='Average Mortality Rate',
            barmode='group',
            template='plotly_white',
            height=500
        )
    else:
        sex_data = df.groupby(sex_col)[mortality_col].mean()
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=sex_data.index,
            y=sex_data.values,
            marker_color=[CHART_COLORS['primary'], CHART_COLORS['secondary']],
            text=sex_data.values,
            texttemplate='%{text:.4f}',
            textposition='outside'
        ))
        
        fig.update_layout(
            title='Sex-Based Mortality Comparison',
            xaxis_title='Sex',
            yaxis_title='Average Mortality Rate',
            template='plotly_white',
            height=500
        )
    
    return fig

def plot_correlation_heatmap(df, numeric_cols=None):
    """Plot correlation heatmap"""
    if numeric_cols is None:
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    corr_matrix = df[numeric_cols].corr()
    
    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.index,
        colorscale='RdBu',
        zmid=0,
        text=corr_matrix.values,
        texttemplate='%{text:.2f}',
        textfont={"size": 10},
        colorbar=dict(title="Correlation")
    ))
    
    fig.update_layout(
        title='Correlation Heatmap',
        template='plotly_white',
        height=600,
        width=800
    )
    return fig

def plot_actual_vs_predicted(actual, predicted, model_name="Model"):
    """Plot actual vs predicted values"""
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=actual,
        y=predicted,
        mode='markers',
        name='Predictions',
        marker=dict(color=CHART_COLORS['primary'], size=8, opacity=0.6)
    ))
    
    # Add perfect prediction line
    min_val = min(min(actual), min(predicted))
    max_val = max(max(actual), max(predicted))
    fig.add_trace(go.Scatter(
        x=[min_val, max_val],
        y=[min_val, max_val],
        mode='lines',
        name='Perfect Prediction',
        line=dict(color=CHART_COLORS['danger'], width=2, dash='dash')
    ))
    
    fig.update_layout(
        title=f'Actual vs Predicted - {model_name}',
        xaxis_title='Actual Mortality Rate',
        yaxis_title='Predicted Mortality Rate',
        template='plotly_white',
        height=500
    )
    return fig

def plot_residuals(actual, predicted, model_name="Model"):
    """Plot residuals"""
    residuals = actual - predicted
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Residuals vs Predicted', 'Residual Distribution'),
        column_widths=[0.6, 0.4]
    )
    
    # Residuals vs Predicted
    fig.add_trace(
        go.Scatter(
            x=predicted,
            y=residuals,
            mode='markers',
            name='Residuals',
            marker=dict(color=CHART_COLORS['primary'], size=6, opacity=0.6)
        ),
        row=1, col=1
    )
    
    # Add zero line
    fig.add_hline(y=0, line_dash="dash", line_color=CHART_COLORS['danger'], row=1, col=1)
    
    # Residual distribution
    fig.add_trace(
        go.Histogram(
            x=residuals,
            name='Distribution',
            marker_color=CHART_COLORS['secondary'],
            nbinsx=30
        ),
        row=1, col=2
    )
    
    fig.update_layout(
        title=f'Residual Analysis - {model_name}',
        template='plotly_white',
        height=500,
        showlegend=False
    )
    
    fig.update_xaxes(title_text="Predicted", row=1, col=1)
    fig.update_yaxes(title_text="Residuals", row=1, col=1)
    fig.update_xaxes(title_text="Residuals", row=1, col=2)
    fig.update_yaxes(title_text="Frequency", row=1, col=2)
    
    return fig

def plot_forecast_comparison(historical, forecast_lr=None, forecast_ann=None, years=None):
    """Plot historical vs forecasted mortality rates"""
    fig = go.Figure()
    
    # Historical data
    fig.add_trace(go.Scatter(
        x=historical['Year'],
        y=historical['Mortality_Rate'],
        mode='lines+markers',
        name='Historical',
        line=dict(color=CHART_COLORS['primary'], width=2),
        marker=dict(size=6)
    ))
    
    # Linear Regression forecast
    if forecast_lr is not None:
        fig.add_trace(go.Scatter(
            x=forecast_lr['Year'],
            y=forecast_lr['Mortality_Rate'],
            mode='lines+markers',
            name='Linear Regression Forecast',
            line=dict(color=CHART_COLORS['success'], width=2, dash='dash'),
            marker=dict(size=6)
        ))
    
    # ANN forecast
    if forecast_ann is not None:
        fig.add_trace(go.Scatter(
            x=forecast_ann['Year'],
            y=forecast_ann['Mortality_Rate'],
            mode='lines+markers',
            name='ANN Forecast',
            line=dict(color=CHART_COLORS['secondary'], width=2, dash='dot'),
            marker=dict(size=6)
        ))
    
    fig.update_layout(
        title='Historical vs Forecasted Mortality Rates',
        xaxis_title='Year',
        yaxis_title='Mortality Rate',
        hovermode='x unified',
        template='plotly_white',
        height=500
    )
    return fig

def plot_model_comparison(metrics_dict):
    """Plot model comparison metrics"""
    models = list(metrics_dict.keys())
    metrics = ['RMSE', 'MAE', 'R²', 'MAPE']
    
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=metrics,
        specs=[[{"type": "bar"}, {"type": "bar"}],
               [{"type": "bar"}, {"type": "bar"}]]
    )
    
    colors = [CHART_COLORS['primary'], CHART_COLORS['secondary']]
    
    for i, metric in enumerate(metrics):
        row = (i // 2) + 1
        col = (i % 2) + 1
        
        values = [metrics_dict[model].get(metric, 0) for model in models]
        
        fig.add_trace(
            go.Bar(
                x=models,
                y=values,
                name=metric,
                marker_color=colors[i % len(colors)],
                text=values,
                texttemplate='%{text:.4f}',
                textposition='outside',
                showlegend=False
            ),
            row=row, col=col
        )
    
    fig.update_layout(
        title='Model Performance Comparison',
        template='plotly_white',
        height=600
    )
    
    return fig
