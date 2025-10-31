import { useAppDispatch } from '@/store'
import { login } from '@/store/thunks/authThunks'
import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'

export const Login: React.FC = () => {
	const dispatch = useAppDispatch()
	const navigate = useNavigate()
	const [username, setUsername] = useState('')
	const [password, setPassword] = useState('')

	const handleSubmit = async (e: React.FormEvent) => {
		e.preventDefault()
		try {
			await dispatch(login({ username, password }) as any).unwrap()
			navigate('/')
		} catch (err) {
			// TODO: show error
			console.error(err)
		}
	}

	return (
		<div className="min-h-screen flex items-center justify-center bg-gray-50 py-12 px-4 sm:px-6 lg:px-8">
			<div className="max-w-md w-full space-y-8">
				<div>
					<h1 className="mt-6 text-center text-3xl font-bold text-gray-900">
						Sign in to your account
					</h1>
				</div>
				<form onSubmit={handleSubmit} className="mt-8 space-y-6">
					<div className="rounded-md shadow-sm -space-y-px">
						<div>
							<label htmlFor="email" className="sr-only">Username or email</label>
							<input
								id="username"
								name="username"
								type="text"
								required
								className="form-input relative block w-full rounded-t-md border-0 py-3 text-gray-900 ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:z-10 focus:ring-2 focus:ring-inset focus:ring-primary-600"
								placeholder="Username or email"
								value={username}
								onChange={(e) => setUsername(e.target.value)}
							/>
						</div>
						<div>
							<label htmlFor="password" className="sr-only">Password</label>
							<input
								id="password"
								name="password"
								type="password"
								required
								className="form-input relative block w-full rounded-b-md border-0 py-3 text-gray-900 ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:z-10 focus:ring-2 focus:ring-inset focus:ring-primary-600"
								placeholder="Password"
								value={password}
								onChange={(e) => setPassword(e.target.value)}
							/>
						</div>
					</div>

					<div className="flex flex-col space-y-4">
						<button
							type="submit"
							className="btn-primary relative w-full justify-center rounded-md py-3 text-sm font-semibold focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2"
						>
							Sign in
						</button>
						<a
							href="/auth/linkedin/callback"
							className="btn-outline relative w-full justify-center rounded-md py-3 text-sm font-semibold focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2"
						>
							Sign in with LinkedIn
						</a>
					</div>
				</form>
			</div>
		</div>
	)
}
