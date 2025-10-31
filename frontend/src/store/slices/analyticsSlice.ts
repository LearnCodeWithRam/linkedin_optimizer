import { createSlice } from '@reduxjs/toolkit'

const analyticsSlice = createSlice({
	name: 'analytics',
	initialState: {
		dashboardData: null as any | null,
		loading: false,
		error: null as string | null,
	},
	reducers: {
		setDashboardData(state, action) {
			state.dashboardData = action.payload
			state.loading = false
			state.error = null
		},
		setLoading(state, action) {
			state.loading = action.payload
		},
		setError(state, action) {
			state.error = action.payload
			state.loading = false
		},
	},
})

export const { setDashboardData, setLoading, setError } = analyticsSlice.actions
export default analyticsSlice.reducer
