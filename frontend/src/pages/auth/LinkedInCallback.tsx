import api from '@/services/api'
import { useAppDispatch } from '@/store'
import { setCredentials } from '@/store/slices/authSlice'
import React, { useEffect } from 'react'
import { useLocation, useNavigate } from 'react-router-dom'

export const LinkedInCallback: React.FC = () => {
	const loc = useLocation()
	const navigate = useNavigate()
	const dispatch = useAppDispatch()

	useEffect(() => {
		const params = new URLSearchParams(loc.search)
		const code = params.get('code')
		if (!code) {
			navigate('/auth/login')
			return
		}

			;(async () => {
				try {
					const res = await api.post('/auth/linkedin/callback/', { code })
					const token = res.data.access || res.data.token
					const refresh = res.data.refresh || res.data.refresh_token || null
					dispatch(setCredentials({ token, refreshToken: refresh, user: res.data.user || null }))
					navigate('/')
				} catch (err) {
					console.error(err)
					navigate('/auth/login')
				}
			})()
	}, [loc.search, dispatch, navigate])

	return <div className="p-8">Processing LinkedIn callback...</div>
}
