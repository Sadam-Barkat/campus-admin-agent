import React from 'react';
import { useAnalytics } from '@/hooks/useApi';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { BarChart3, Users, TrendingUp, Clock, Loader2, AlertCircle } from 'lucide-react';
import { Button } from '@/components/ui/button';
import { Link } from 'react-router-dom';

const Analytics: React.FC = () => {
  const { data: analytics, isLoading, error } = useAnalytics();

  if (error) {
    // Check if it's a 403 error (admin access required)
    const isAccessDenied = error instanceof Error && error.message.includes('403');
    
    if (isAccessDenied) {
      return (
        <div className="p-6">
          <div className="max-w-md mx-auto text-center mt-20">
            <div className="flex items-center justify-center w-16 h-16 bg-red-100 rounded-full mx-auto mb-6">
              <AlertCircle className="h-8 w-8 text-red-600" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-3">Admin Access Required</h2>
            <p className="text-gray-600 mb-6">
              You need administrator privileges to view analytics data.
            </p>
            <Button asChild>
              <Link to="/chat">
                Return to Chat
              </Link>
            </Button>
          </div>
        </div>
      );
    }

    return (
      <div className="p-6">
        <Card className="border-red-200 bg-red-50">
          <CardContent className="pt-6">
            <p className="text-red-600">Failed to load analytics. Please try again.</p>
          </CardContent>
        </Card>
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="flex items-center justify-center py-12">
        <Loader2 className="h-8 w-8 animate-spin text-primary" />
      </div>
    );
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center gap-3">
        <div className="flex items-center justify-center w-10 h-10 bg-gradient-to-r from-primary to-accent rounded-xl">
          <BarChart3 className="h-5 w-5 text-white" />
        </div>
        <div>
          <h1 className="text-2xl font-bold text-gray-900">Analytics Dashboard</h1>
          <p className="text-gray-500">Campus administration insights and metrics</p>
        </div>
      </div>

      {/* KPI Cards */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
        <Card className="border border-blue-200 bg-gradient-to-br from-blue-50 to-blue-100/50">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-blue-800">
              Total Students
            </CardTitle>
            <Users className="h-4 w-4 text-blue-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-blue-900">
              {analytics?.total_students?.toLocaleString() || 0}
            </div>
            <p className="text-xs text-blue-600 mt-1">
              Enrolled students
            </p>
          </CardContent>
        </Card>

        <Card className="border border-green-200 bg-gradient-to-br from-green-50 to-green-100/50">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-green-800">
              Active (7 Days)
            </CardTitle>
            <TrendingUp className="h-4 w-4 text-green-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-green-900">
              {analytics?.active_students_last_7_days?.toLocaleString() || 0}
            </div>
            <p className="text-xs text-green-600 mt-1">
              Active this week
            </p>
          </CardContent>
        </Card>

        <Card className="border border-purple-200 bg-gradient-to-br from-purple-50 to-purple-100/50">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-purple-800">
              Departments
            </CardTitle>
            <BarChart3 className="h-4 w-4 text-purple-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-purple-900">
              {analytics?.students_by_department?.length || 0}
            </div>
            <p className="text-xs text-purple-600 mt-1">
              Active departments
            </p>
          </CardContent>
        </Card>

        <Card className="border border-orange-200 bg-gradient-to-br from-orange-50 to-orange-100/50">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium text-orange-800">
              Recent Onboarded
            </CardTitle>
            <Clock className="h-4 w-4 text-orange-600" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-orange-900">
              {analytics?.recent_onboarded?.length || 0}
            </div>
            <p className="text-xs text-orange-600 mt-1">
              New students
            </p>
          </CardContent>
        </Card>
      </div>

      {/* Charts Row */}
      <div className="grid gap-6 lg:grid-cols-2">
        {/* Students by Department */}
        <Card>
          <CardHeader>
            <CardTitle>Students by Department</CardTitle>
            <CardDescription>
              Distribution of students across departments
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {analytics?.students_by_department?.map((dept, index) => {
                const maxCount = Math.max(...(analytics.students_by_department?.map(d => d.count) || [0]));
                const percentage = maxCount > 0 ? (dept.count / maxCount) * 100 : 0;
                
                return (
                  <div key={dept.department} className="space-y-2">
                    <div className="flex items-center justify-between text-sm">
                      <span className="font-medium text-gray-700">{dept.department}</span>
                      <span className="text-gray-500">{dept.count} students</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-gradient-to-r from-primary to-accent h-2 rounded-full transition-all duration-500 ease-out"
                        style={{ width: `${percentage}%` }}
                      />
                    </div>
                  </div>
                );
              })}
              
              {(!analytics?.students_by_department || analytics.students_by_department.length === 0) && (
                <p className="text-gray-500 text-center py-8">No department data available</p>
              )}
            </div>
          </CardContent>
        </Card>

        {/* Recent Onboarded Students */}
        <Card>
          <CardHeader>
            <CardTitle>Recently Onboarded</CardTitle>
            <CardDescription>
              Latest students added to the system
            </CardDescription>
          </CardHeader>
          <CardContent>
            <div className="space-y-4">
              {analytics?.recent_onboarded?.map((student) => (
                <div key={student.id} className="flex items-center space-x-4 p-3 rounded-lg bg-gray-50 hover:bg-gray-100 transition-colors">
                  <div className="flex items-center justify-center w-10 h-10 bg-gradient-to-r from-primary to-accent rounded-full text-white text-sm font-medium">
                    {student.name.charAt(0).toUpperCase()}
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-medium text-gray-900 truncate">
                      {student.name}
                    </p>
                    <p className="text-sm text-gray-500 truncate">
                      {student.email}
                    </p>
                  </div>
                  <div className="text-xs text-gray-400">
                    {student.department}
                  </div>
                </div>
              ))}
              
              {(!analytics?.recent_onboarded || analytics.recent_onboarded.length === 0) && (
                <p className="text-gray-500 text-center py-8">No recent onboarding data</p>
              )}
            </div>
          </CardContent>
        </Card>
      </div>
    </div>
  );
};

export default Analytics;