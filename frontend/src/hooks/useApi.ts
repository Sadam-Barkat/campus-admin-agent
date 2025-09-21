import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { APIClient, API_BASE_URL } from '@/lib/api';
import { useAuth } from '@/contexts/AuthContext';

// Types
export interface LoginRequest {
  email: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
}

export interface Student {
  id: number;
  name: string;
  department: string;
  email: string;
}

export interface StudentCreate {
  name: string;
  department: string;
  email: string;
  password: string;
}

export interface StudentUpdate {
  name?: string;
  department?: string;
  email?: string;
}

export interface Analytics {
  total_students: number;
  students_by_department: { department: string; count: number }[];
  recent_onboarded: Student[];
  active_students_last_7_days: number;
}

export const useApiClient = () => {
  const { token, logout } = useAuth();
  
  return new APIClient(
    API_BASE_URL,
    () => token,
    logout
  );
};

// Auth hooks
export const useLogin = () => {
  const api = useApiClient();
  
  return useMutation({
    mutationFn: async (credentials: LoginRequest): Promise<LoginResponse> => {
      return api.post<LoginResponse>('/auth/login', credentials);
    },
  });
};

// Student auth hook
export const useStudentLogin = () => {
  const api = useApiClient();
  
  return useMutation({
    mutationFn: async (credentials: LoginRequest): Promise<LoginResponse> => {
      return api.post<LoginResponse>('/students/login', credentials);
    },
  });
};

// Student hooks
export const useStudents = () => {
  const api = useApiClient();
  const { isAuthenticated } = useAuth();
  
  return useQuery({
    queryKey: ['students'],
    queryFn: () => api.get<Student[]>('/students/'),
    enabled: isAuthenticated,
  });
};

export const useStudent = (id: number) => {
  const api = useApiClient();
  const { isAuthenticated } = useAuth();
  
  return useQuery({
    queryKey: ['student', id],
    queryFn: () => api.get<Student>(`/students/${id}`),
    enabled: isAuthenticated && !!id,
  });
};

export const useCreateStudent = () => {
  const api = useApiClient();
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (student: StudentCreate) => api.post<Student>('/students/', student),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] });
    },
  });
};

export const useUpdateStudent = () => {
  const api = useApiClient();
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: ({ id, data }: { id: number; data: StudentUpdate }) =>
      api.put<Student>(`/students/${id}`, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] });
    },
  });
};

export const useDeleteStudent = () => {
  const api = useApiClient();
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (id: number) => api.delete(`/students/${id}`),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['students'] });
    },
  });
};

// Analytics hooks
export const useAnalytics = () => {
  const api = useApiClient();
  const { isAuthenticated } = useAuth();
  
  return useQuery({
    queryKey: ['analytics'],
    queryFn: () => api.get<Analytics>('/analytics/'),
    enabled: isAuthenticated,
  });
};