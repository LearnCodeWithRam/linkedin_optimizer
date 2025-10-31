import api from '@/services/api'
import { setDashboardData, setError, setLoading } from '@/store/slices/analyticsSlice'
import { createAsyncThunk } from '@reduxjs/toolkit'

export const fetchDashboardData = createAsyncThunk(
	'analytics/fetchDashboardData',
	async (_, { dispatch, rejectWithValue }) => {
		dispatch(setLoading(true))
		try {
			const res = await api.get('/analytics/dashboard/')
			dispatch(setDashboardData(res.data))
			return res.data
		} catch (err: any) {
			dispatch(setError(err?.response?.data || 'Failed to fetch dashboard'))
			return rejectWithValue(err?.response?.data || { detail: 'Failed to fetch dashboard' })
		} finally {
			dispatch(setLoading(false))
		}
	}
)

export default fetchDashboardData
