// src/pages/Dashboard.tsx
import { LineChart } from '@/components/charts/LineChart';
import { Badge } from '@/components/common/Badge';
import { Card, CardBody, CardHeader } from '@/components/common/Card';
import { RootState } from '@/store';
import { fetchDashboardData } from '@/store/thunks/analyticsThunks';
import {
    ArrowDownIcon,
    ArrowUpIcon,
    ChatBubbleLeftIcon,
    EyeIcon,
    HeartIcon,
    ShareIcon,
} from '@heroicons/react/24/outline';
import React, { useEffect } from 'react';
import { useDispatch, useSelector } from 'react-redux';

interface StatCardProps {
  title: string;
  value: string | number;
  change: number;
  icon: React.ElementType;
  iconBgColor: string;
  iconColor: string;
}

const StatCard: React.FC<StatCardProps> = ({ 
  title, 
  value, 
  change, 
  icon: Icon,
  iconBgColor,
  iconColor,
}) => {
  const isPositive = change >= 0;
  
  return (
    <Card hover>
      <CardBody>
        <div className="flex items-center justify-between">
          <div className="flex-1">
            <p className="text-sm font-medium text-gray-500 uppercase tracking-wide">{title}</p>
            <p className="mt-2 text-3xl font-bold text-gray-900">{value}</p>
            <div className="mt-2 flex items-center">
              <span className={`flex items-center text-sm font-medium ${isPositive ? 'text-success-700' : 'text-error-700'}`}>
                {isPositive ? (
                  <ArrowUpIcon className="h-4 w-4 mr-1" />
                ) : (
                  <ArrowDownIcon className="h-4 w-4 mr-1" />
                )}
                {Math.abs(change)}%
              </span>
              <span className="ml-2 text-sm text-gray-500">vs last period</span>
            </div>
          </div>
          <div className={`p-3 rounded-lg ${iconBgColor}`}>
            <Icon className={`h-6 w-6 ${iconColor}`} />
          </div>
        </div>
      </CardBody>
    </Card>
  );
};

export const Dashboard: React.FC = () => {
  const dispatch = useDispatch();
  const { dashboardData, loading } = useSelector((state: RootState) => state.analytics);

  useEffect(() => {
    dispatch(fetchDashboardData() as any);
  }, [dispatch]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="spinner h-12 w-12 border-primary-600" />
      </div>
    );
  }

  const stats = [
    {
      title: 'Total Likes',
      value: dashboardData?.totalLikes || 0,
      change: 12.5,
      icon: HeartIcon,
      iconBgColor: 'bg-pink-100',
      iconColor: 'text-pink-600',
    },
    {
      title: 'Total Comments',
      value: dashboardData?.totalComments || 0,
      change: 8.2,
      icon: ChatBubbleLeftIcon,
      iconBgColor: 'bg-blue-100',
      iconColor: 'text-blue-600',
    },
    {
      title: 'Total Shares',
      value: dashboardData?.totalShares || 0,
      change: -3.1,
      icon: ShareIcon,
      iconBgColor: 'bg-green-100',
      iconColor: 'text-green-600',
    },
    {
      title: 'Total Impressions',
      value: dashboardData?.totalImpressions || 0,
      change: 15.8,
      icon: EyeIcon,
      iconBgColor: 'bg-purple-100',
      iconColor: 'text-purple-600',
    },
  ];

  return (
    <div className="space-y-6">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-1 text-sm text-gray-500">
            Overview of your LinkedIn post performance
          </p>
        </div>
        <div className="flex items-center gap-3">
          <select className="form-input py-2 text-sm">
            <option>Last 30 days</option>
            <option>Last 90 days</option>
            <option>Last 6 months</option>
            <option>Last year</option>
          </select>
        </div>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
        {stats.map((stat) => (
          <StatCard key={stat.title} {...stat} />
        ))}
      </div>

      {/* Charts Row */}
      <div className="grid grid-cols-1 gap-6 lg:grid-cols-2">
        <LineChart
          title="Engagement Trends"
          data={dashboardData?.engagementTrends || []}
          dataKeys={[
            { key: 'likes', name: 'Likes', color: '#ec4899' },
            { key: 'comments', name: 'Comments', color: '#3b82f6' },
            { key: 'shares', name: 'Shares', color: '#10b981' },
          ]}
          xAxisKey="date"
          height={300}
        />
        
        <Card>
          <CardHeader>
            <h3 className="text-lg font-semibold text-gray-900">Top Performing Posts</h3>
          </CardHeader>
          <CardBody>
            <div className="space-y-4">
              {dashboardData?.topPosts?.slice(0, 5).map((post: any) => (
                <div key={post.id} className="flex items-start gap-3 pb-4 border-b border-gray-200 last:border-0 last:pb-0">
                  <div className="flex-1 min-w-0">
                    <p className="text-sm text-gray-900 line-clamp-2">{post.content}</p>
                    <div className="mt-2 flex items-center gap-3 text-xs text-gray-500">
                      <span className="flex items-center">
                        <HeartIcon className="h-4 w-4 mr-1" />
                        {post.likes_count}
                      </span>
                      <span className="flex items-center">
                        <ChatBubbleLeftIcon className="h-4 w-4 mr-1" />
                        {post.comments_count}
                      </span>
                      <span className="flex items-center">
                        <ShareIcon className="h-4 w-4 mr-1" />
                        {post.shares_count}
                      </span>
                    </div>
                  </div>
                  <Badge variant="success">{post.engagement_rate}%</Badge>
                </div>
              ))}
            </div>
          </CardBody>
        </Card>
      </div>

      {/* Recent Activity */}
      <Card>
        <CardHeader>
          <div className="flex items-center justify-between">
            <h3 className="text-lg font-semibold text-gray-900">Recent Recommendations</h3>
            <a href="/recommendations" className="text-sm font-medium text-primary-600 hover:text-primary-700">
              View all
            </a>
          </div>
        </CardHeader>
        <CardBody>
          <div className="space-y-4">
            {dashboardData?.recentRecommendations?.map((rec: any) => (
              <div key={rec.id} className="flex items-start gap-4">
                <div className="flex-shrink-0">
                  <div className="h-10 w-10 rounded-lg bg-primary-100 flex items-center justify-center">
                    <LightBulbIcon className="h-5 w-5 text-primary-600" />
                  </div>
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900">{rec.title}</p>
                  <p className="mt-1 text-sm text-gray-500">{rec.description}</p>
                  <div className="mt-2 flex items-center gap-2">
                    <Badge variant="info">{rec.recommendation_type}</Badge>
                    <span className="text-xs text-gray-500">
                      Confidence: {rec.confidence_score}%
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </CardBody>
      </Card>
    </div>
  );
};