import Layout from '@/components/layout/Layout'
import { Dashboard } from '@/pages/Dashboard'
import { LinkedInCallback } from '@/pages/auth/LinkedInCallback'
import { Login } from '@/pages/auth/Login'
import PostsList from '@/pages/posts/PostsList'
import PrivateRoute from '@/routes/PrivateRoute'
import PublicRoute from '@/routes/PublicRoute'
import React, { Suspense } from 'react'
import { Navigate, Route, Routes } from 'react-router-dom'

const App: React.FC = () => {
	return (
		<Suspense fallback={<div className="p-8">Loading...</div>}>
			<Routes>
				<Route path="/auth" element={<PublicRoute />}>
					<Route path="login" element={<Login />} />
					<Route path="linkedin/callback" element={<LinkedInCallback />} />
				</Route>

						<Route path="/" element={<PrivateRoute />}>
							<Route element={<Layout />}> 
								<Route index element={<Dashboard />} />
								<Route path="posts" element={<PostsList />} />
							</Route>
						</Route>

				<Route path="*" element={<Navigate to="/" replace />} />
			</Routes>
		</Suspense>
	)
}

export default App
